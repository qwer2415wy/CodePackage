package me.sun.hunterbow;

import org.bukkit.Bukkit;
import org.bukkit.block.Block;
import org.bukkit.entity.Arrow;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.entity.ProjectileHitEvent;
import org.bukkit.event.player.PlayerRespawnEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.*;

public final class HunterBow extends JavaPlugin implements Listener {
    /**
     * This Map will store a UUID as key (Player UUID) and a List of ItemStack as value
     * Player will have a List assigned to his key when they die IF they have special item to restore
     * on respawn
     */
    private final Map<UUID, List<ItemStack>> keepItems = new HashMap<>();

    @Override
    public void onEnable()
    {
        Bukkit.getPluginManager().registerEvents(this, this);
    }

    @EventHandler
    public void onPlayerDeath(PlayerDeathEvent e)
    {
        // Create the List who will store all items to keep for the current dead player (restore on respawn)
        final List<ItemStack> toKeep = new ArrayList<>();

        // Iterate all items in player drops
        for (ItemStack item : e.getDrops())
        {
            // Check if this item has item meta
            if (item.hasItemMeta())
            {
                final ItemMeta meta = item.getItemMeta();
                // Check if item meta has display name and if name is equals to your need
                if (meta.hasDisplayName() && meta.getDisplayName().equals("獵人之弓"))
                {
                    // Add the item to the list
                    toKeep.add(item);
                }
            }
        }

        // Check if there is items in the list created before (if there is items to restore on respawn)
        if (!toKeep.isEmpty())
        {
            /*
             *  If yes we remove all items in this list from the drop
             *  and we put the List in the Map using the Player UUID as key
             */
            e.getDrops().removeAll(toKeep);
            keepItems.put(e.getEntity().getUniqueId(), toKeep);
        }
    }

    @EventHandler
    public void onPlayerRespawn(PlayerRespawnEvent e)
    {
        // On respawn we get the List from the Map
        final List<ItemStack> toRestore = keepItems.get(e.getPlayer().getUniqueId());

        // We check if the List "exist" in the Map, if it's equals to null there is not value for this player in map
        if (toRestore != null)
        {
            // We give back to player all items and remove him from the Map
            e.getPlayer().getInventory().addItem(toRestore.toArray(new ItemStack[0]));
            keepItems.remove(e.getPlayer().getUniqueId());
        }
    }
    @EventHandler
    public void Bowshoot(ProjectileHitEvent e) {
        Block block = e.getHitBlock();
        Arrow arrow = (Arrow) e.getEntity();
        if (arrow.getShooter() instanceof Player) {
            if (block != null) {
                block.breakNaturally();
            }
        }
    }
}
