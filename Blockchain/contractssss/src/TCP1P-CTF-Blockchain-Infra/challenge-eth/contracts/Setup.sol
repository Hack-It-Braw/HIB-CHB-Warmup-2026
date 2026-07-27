// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.20;

import "./Vault.sol";

contract Setup {
    WarmupVault public immutable TARGET;

    constructor() payable {
        TARGET = new WarmupVault();
    }

    function isSolved() external view returns (bool) {
        return TARGET.opened();
    }
}