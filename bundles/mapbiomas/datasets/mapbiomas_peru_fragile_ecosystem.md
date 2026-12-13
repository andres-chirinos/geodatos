---
type: "Dataset"
title: "fragile_ecosystem"
description: "Capa vectorial mapbiomas-peru:fragile_ecosystem de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/metadata.json"
    title: "Metadatos de mapbiomas-peru:fragile_ecosystem en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fragile_ecosystem"
    alt_label:
      - "mapbiomas-peru:fragile_ecosystem"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 467262
      sha256: "5735597a243c348347cee216ef3ca3527d4c1de8376597f4edbfe1270bebf7a4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2090363
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99942
      sha256: "1ed8f0f849351d06b7de951336162e080daca49b4f861f5ce25f0dc9c45ad84b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.6663, -18.0407, -70.1233, -0.9819]
---

# fragile_ecosystem

Capa vectorial mapbiomas-peru:fragile_ecosystem de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:fragile_ecosystem`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-80.6663, -18.0407, -70.1233, -0.9819]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_fragile_ecosystem`).
[^metadata]: Metadatos de mapbiomas-peru:fragile_ecosystem en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_fragile_ecosystem/datapackage.json`).
