local function get_data()
    local coords = {}
    for line in io.lines(PreplanImages.datapath..PreplanImages.select) do
        local x, y = line:match("([^,]*),([^,]*)")
        table.insert(coords, { x, y })
    end
    return coords
end
if managers.menu_component._preplanning_map and managers.menu_component._preplanning_map.custom_draw_point then
    local map = managers.menu_component._preplanning_map
    local coords = get_data()
    local switch = false
    for _,point in pairs(coords) do
        if switch then
            map:custom_draw_point(point[1]+100, point[2]+100)
            map:end_drawing()
        else
            map:start_drawing()
            map:custom_draw_point(point[1]+100, point[2]+100)
        end
        switch = not switch
    end
    map:end_drawing()
end