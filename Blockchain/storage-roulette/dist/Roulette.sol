// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Roulette {
    address public owner;
    bytes32 private secretFlag;

    constructor(bytes32 initialSecret) {
        owner = msg.sender;
        secretFlag = initialSecret;
    }
}
