---
type: "Dataset"
title: "ecorregions_seam"
description: "Capa vectorial mapbiomas-paraguay:ecorregions_seam de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:ecorregions_seam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecorregions_seam"
    alt_label:
      - "mapbiomas-paraguay:ecorregions_seam"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 146695
      sha256: "ae69f453beb987dd69bc23b7ee76aa69a0373fe9e6f31e6a329a57accc8e000c"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 522813
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89819
      sha256: "d447f0aca0229978eb71bdb0f597e37194a4b060abe33d6c4807d8efda0964dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.6438, -27.5715, -54.2571, -19.2896]
---

# ecorregions_seam

Capa vectorial mapbiomas-paraguay:ecorregions_seam de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:ecorregions_seam`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-62.6438, -27.5715, -54.2571, -19.2896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_seam`).
[^metadata]: Metadatos de mapbiomas-paraguay:ecorregions_seam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_seam/datapackage.json`).
