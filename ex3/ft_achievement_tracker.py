def main() -> None:
    print("=== Achievement Tracker System ===\n")
    alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
    bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie = {'level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon',
               'perfectionist'}
    print("Player alice achievements:", alice)
    print("Player bob achievements:", bob)
    print("Player charlie achievements:", charlie)
    print()
    print("=== Achievement Analytics ===")
    all_unique = alice.union(bob, charlie)
    print("All unique achievements:", all_unique)
    print(f"Total unique achievements: {len(all_unique)}\n")
    common_ones = alice.intersection(bob, charlie)
    print("Common to all players: ", common_ones)
    alice_rare = alice.difference(bob, charlie)
    bob_rare = bob.difference(alice, charlie)
    charlie_rare = charlie.difference(alice, bob)
    rare_ones = alice_rare.union(bob_rare, charlie_rare)
    print(f"Rare achievements (1 player): {rare_ones}\n")
    alice_bob_common = alice.intersection(bob)
    print("Alice vs Bob common:", alice_bob_common)
    print("Alice unique:", alice.difference(bob))
    print("Bob unique:", bob.difference(alice))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"{e.__class__.__name__} occured: {e}")
