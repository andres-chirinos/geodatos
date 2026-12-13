---
type: "Dataset"
title: "ecorregion"
description: "Capa vectorial mapbiomas-argentina:ecorregion de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/metadata.json"
    title: "Metadatos de mapbiomas-argentina:ecorregion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecorregion"
    alt_label:
      - "mapbiomas-argentina:ecorregion"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68164
      sha256: "9763e985fb7a6d7e4a8e06646e337ddad4c852320b0026e602938185025e23bb"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 197547
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87637
      sha256: "9205c73b594aedc8f708b64c279eaeee2a5588fd2779eeb2a4891204de1a8b98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5591, -55.0471, -53.6392, -21.7776]
---

# ecorregion

Capa vectorial mapbiomas-argentina:ecorregion de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:ecorregion`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-73.5591, -55.0471, -53.6392, -21.7776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_ecorregion`).
[^metadata]: Metadatos de mapbiomas-argentina:ecorregion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_ecorregion/datapackage.json`).
