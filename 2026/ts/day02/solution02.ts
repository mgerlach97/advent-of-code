export const ROBOT_WAYPOINTS = "roygbv";
export const MAX_DISTANCE = ROBOT_WAYPOINTS.length;

export function calculateDistance(currentIndex: number, destinationIndex: number): number {
    const distance = (destinationIndex - currentIndex + MAX_DISTANCE) % MAX_DISTANCE;
    if (distance !== 0) return distance;
    return MAX_DISTANCE;
}
