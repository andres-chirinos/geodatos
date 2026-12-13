---
type: "Dataset"
title: "river_basin_district"
description: "Capa vectorial mapbiomas-ecuador:river_basin_district de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:river_basin_district en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "river_basin_district"
    alt_label:
      - "mapbiomas-ecuador:river_basin_district"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1002931
      sha256: "12219fee570a1b2da9dd7beaab55f1d2ae67d48c495b45d476f1390b2273948e"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4870602
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 261668
      sha256: "276e7baedf4091852cd9d982aa4f7b2cd184aec1d91663f49244cc8663f638d8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-91.8245, -5.0156, -75.189, 1.4557]
---

# river_basin_district

Capa vectorial mapbiomas-ecuador:river_basin_district de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:river_basin_district`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-91.8245, -5.0156, -75.189, 1.4557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_river_basin_district`).
[^metadata]: Metadatos de mapbiomas-ecuador:river_basin_district en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_river_basin_district/datapackage.json`).
