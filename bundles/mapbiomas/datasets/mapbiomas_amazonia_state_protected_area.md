---
type: "Dataset"
title: "state-protected-area"
description: "Capa vectorial mapbiomas-amazonia:state-protected-area de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/metadata.json"
    title: "Metadatos de mapbiomas-amazonia:state-protected-area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "state-protected-area"
    alt_label:
      - "mapbiomas-amazonia:state-protected-area"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10457486
      sha256: "408a9d5b6b8b7bf6a2f87cca776a4104983adde0f307ecbc85519851341a19e3"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62753820
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1726659
      sha256: "59829c47eddf2a87cfd77660ef35ef56f209975e636f4c8ce33e3e05a99fccf8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.428, -19.7616, -43.4607, 9.82]
---

# state-protected-area

Capa vectorial mapbiomas-amazonia:state-protected-area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia:state-protected-area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 721
- **Extensión WGS84:** `[-79.428, -19.7616, -43.4607, 9.82]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_state_protected_area`).
[^metadata]: Metadatos de mapbiomas-amazonia:state-protected-area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_state_protected_area/datapackage.json`).
