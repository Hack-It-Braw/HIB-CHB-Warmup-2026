// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.20;

contract WarmupVault {
    bool public opened;
    address public solver;

    function open(bytes32 key) external {
        require(msg.sender != tx.origin, "EOA is not allowed");

        require(
            key == keccak256(abi.encodePacked("HIBCHB26 warmup")),
            "Wrong key"
        );

        opened = true;
        solver = tx.origin;
    }
}