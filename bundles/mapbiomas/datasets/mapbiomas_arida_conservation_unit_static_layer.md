---
type: "Dataset"
title: "conservation-unit-static-layer"
description: "Capa vectorial mapbiomas-arida:conservation-unit-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:conservation-unit-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conservation-unit-static-layer"
    alt_label:
      - "mapbiomas-arida:conservation-unit-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11272719
      sha256: "8d9bfa55f022ca410534412c7c94d3617cfdd71c6b1d9aaffd6e2c124d0a7e8d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56626327
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2140900
      sha256: "be2f62260494379bdd78f89511796d3c75ca6a5f45524ebc41f6ffb0e5662234"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9912, -32.9239, -25.2909, 5.2719]
---

# conservation-unit-static-layer

Capa vectorial mapbiomas-arida:conservation-unit-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:conservation-unit-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1936
- **Extensión WGS84:** `[-73.9912, -32.9239, -25.2909, 5.2719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_conservation_unit_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:conservation-unit-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_conservation_unit_static_layer/datapackage.json`).
