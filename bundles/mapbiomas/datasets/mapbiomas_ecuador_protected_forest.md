---
type: "Dataset"
title: "protected_forest"
description: "Capa vectorial mapbiomas-ecuador:protected_forest de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:protected_forest en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "protected_forest"
    alt_label:
      - "mapbiomas-ecuador:protected_forest"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 721599
      sha256: "809b519ecdd343150ab551dede65f780eaf54efc4cd534c3262e84f07ee1cedc"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3196299
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 212813
      sha256: "7434eb15b6d80e5ec07f2d1bb66c746b398bf4c26c734bd7b1d358a8d1377197"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.8094, -4.9125, -75.9306, 1.1238]
---

# protected_forest

Capa vectorial mapbiomas-ecuador:protected_forest de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:protected_forest`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 171
- **Extensión WGS84:** `[-80.8094, -4.9125, -75.9306, 1.1238]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_forest`).
[^metadata]: Metadatos de mapbiomas-ecuador:protected_forest en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_forest/datapackage.json`).
