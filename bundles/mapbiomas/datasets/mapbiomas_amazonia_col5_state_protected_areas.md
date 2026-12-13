---
type: "Dataset"
title: "state_protected_areas"
description: "Capa vectorial mapbiomas-amazonia-col5:state_protected_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/metadata.json"
    title: "Metadatos de mapbiomas-amazonia-col5:state_protected_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "state_protected_areas"
    alt_label:
      - "mapbiomas-amazonia-col5:state_protected_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3538836
      sha256: "0d748829026b8807d1d00e07e6423f2440c40bcf84e7e45f3b3869582bae658c"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14699443
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 470159
      sha256: "4baa72b9bd4bb2f527ce9c77ccfc167e64442f2690310fb5735fa25bf9fffd6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.3086, -20.5196, -43.3993, 4.0958]
---

# state_protected_areas

Capa vectorial mapbiomas-amazonia-col5:state_protected_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia-col5:state_protected_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 423
- **Extensión WGS84:** `[-79.3086, -20.5196, -43.3993, 4.0958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_state_protected_areas`).
[^metadata]: Metadatos de mapbiomas-amazonia-col5:state_protected_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_state_protected_areas/datapackage.json`).
