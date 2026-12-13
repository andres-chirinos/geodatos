---
type: "Dataset"
title: "political_regions"
description: "Capa vectorial mapbiomas-paraguay:political_regions de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:political_regions en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_regions"
    alt_label:
      - "mapbiomas-paraguay:political_regions"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 196519
      sha256: "d90810e37f6e2a44cb5cb9aa32c1b8f51d4237f168636ae98d6f7ac697c162d6"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 762124
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80789
      sha256: "ab2c3ab632946df57cc6010f7b42b45f7bc9940602355d107a941c588ff11d4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.6446, -27.5918, -54.2589, -19.2876]
---

# political_regions

Capa vectorial mapbiomas-paraguay:political_regions de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:political_regions`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-62.6446, -27.5918, -54.2589, -19.2876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_political_regions`).
[^metadata]: Metadatos de mapbiomas-paraguay:political_regions en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_political_regions/datapackage.json`).
