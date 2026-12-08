"""
@file     libs/accounts/services/mfa_service.py
@module   Session and credentials
@description
  Authenticator-app (TOTP) second proof: enrolment with a sealed seed, confirmation, and a check with one step either side that works once per time step.
  In plain words: the seed is stored only sealed; a code works once; a damaged or missing factor is a plain refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/mfa_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-04
@owasp   A07 AC-SEC-PLT-42
"""
import hmac
import re
import uuid
from datetime import datetime

import pyotp

from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.repositories.mfa_factor.contract import MfaFactorRepository
from libs.common import ClockService, SecretCipherService

STEP_SECONDS = 30
WINDOW = 1  # one step either side
ISSUER = "FaceDetectAPI"
CODE_FORM = re.compile(r"[0-9]{6}\Z", re.ASCII)


def _context(user_id: uuid.UUID) -> str:
    return f"mfa:{user_id}"


def totp_step(seed: str, code: object, now: datetime) -> int | None:
    """The time step in which `code` is right for `seed` (one step either side of now), else None. All three steps are always compared."""
    if not isinstance(code, str) or CODE_FORM.match(code) is None:
        return None
    totp = pyotp.TOTP(seed, interval=STEP_SECONDS)
    now_step = int(now.timestamp()) // STEP_SECONDS
    found = None
    for step in range(now_step - WINDOW, now_step + WINDOW + 1):
        if hmac.compare_digest(totp.at(step * STEP_SECONDS), code):
            found = step
    return found


class MfaService:
    """
    @class MfaService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-04
    @owasp A07 AC-SEC-PLT-42
    In plain words: TOTP, one use per time step.
    @dependencies MfaFactorRepository.mark_used, SecretCipherService.decrypt, pyotp
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-04 | no contract | A07 AC-SEC-PLT-42
    """

    def __init__(self, repo: MfaFactorRepository, cipher: SecretCipherService, clock: ClockService) -> None:
        self._repo, self._cipher, self._clock = repo, cipher, clock

    async def begin_enrolment(self, user_id: uuid.UUID, account_name: str) -> dict:
        """
        @method MfaService.begin_enrolment
        @story US-SEC01-016
        Makes a new seed, stores it sealed (the factor is not confirmed), and returns the seed and the authenticator
        address once, for the screen to show as a code. Enrolling again replaces the seed.
        """
        seed = pyotp.random_base32()
        sealed = self._cipher.encrypt(seed, _context(user_id))
        await self._repo.save(MfaFactorModel(id=uuid.uuid4(), user_id=user_id, secret_encrypted=sealed))
        uri = pyotp.TOTP(seed).provisioning_uri(name=str(account_name), issuer_name=ISSUER)
        return {"secret": seed, "uri": uri}

    async def confirm_enrolment(self, user_id: uuid.UUID, code: object) -> bool:
        """
        @method MfaService.confirm_enrolment
        @story US-SEC01-016
        True when the first code is right; the factor is then confirmed and that time step is used up.
        """
        factor = await self._repo.get(user_id)
        if factor is None or factor.confirmed_at is not None:
            return False
        step = self._matching_step(factor, user_id, code)
        if step is None or not await self._repo.mark_used(user_id, step):
            return False
        return await self._repo.confirm(user_id, self._clock.now_utc())

    async def verify(self, user_id: uuid.UUID, code: object) -> bool:
        """
        @method MfaService.verify
        @story US-SEC01-016
        True only for a right code of a confirmed factor whose time step is newer than the last one used. Missing
        factor, unconfirmed factor, damaged seed, wrong code and a repeat all give the same False.
        """
        factor = await self._repo.get(user_id)
        if factor is None or factor.confirmed_at is None:
            return False
        step = self._matching_step(factor, user_id, code)
        return step is not None and await self._repo.mark_used(user_id, step)

    def _matching_step(self, factor: MfaFactorModel, user_id: uuid.UUID, code: object) -> int | None:
        try:
            seed = self._cipher.decrypt(factor.secret_encrypted, _context(user_id))
        except ValueError:
            return None
        return totp_step(seed, code, self._clock.now_utc())
