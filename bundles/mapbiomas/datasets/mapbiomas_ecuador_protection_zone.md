---
type: "Dataset"
title: "protection_zone"
description: "Capa vectorial mapbiomas-ecuador:protection_zone de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:protection_zone en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "protection_zone"
    alt_label:
      - "mapbiomas-ecuador:protection_zone"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 329562
      sha256: "d37ab467201c0cceb2382cbb7aa3a7cf259e660c2f84ba245a100ac6e0cc29fd"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2211963
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124993
      sha256: "5463663748b43b0448e4df6ec46d218b695e0aedbc05dac1a223e242825af18a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.9292, -1.7944, -75.2213, 0.0966]
---

# protection_zone

Capa vectorial mapbiomas-ecuador:protection_zone de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:protection_zone`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-76.9292, -1.7944, -75.2213, 0.0966]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protection_zone`).
[^metadata]: Metadatos de mapbiomas-ecuador:protection_zone en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protection_zone/datapackage.json`).
