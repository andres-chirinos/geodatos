---
type: "Dataset"
title: "connectivity_corridor"
description: "Capa vectorial mapbiomas-ecuador:connectivity_corridor de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:connectivity_corridor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "connectivity_corridor"
    alt_label:
      - "mapbiomas-ecuador:connectivity_corridor"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 172180
      sha256: "67f22ffce7ebc1ff5ac0d1d29f1ce26a6de4ef44c8bb09846b0fc99b57d7779f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 984526
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72980
      sha256: "41971bfb700e837efb8be75727d0cd391d1b3ebe4b04c6091cf5f2f76a8619f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.242, -4.1135, -77.9602, -1.2168]
---

# connectivity_corridor

Capa vectorial mapbiomas-ecuador:connectivity_corridor de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:connectivity_corridor`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-79.242, -4.1135, -77.9602, -1.2168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_connectivity_corridor`).
[^metadata]: Metadatos de mapbiomas-ecuador:connectivity_corridor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_connectivity_corridor/datapackage.json`).
