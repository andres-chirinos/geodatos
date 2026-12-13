---
type: "Dataset"
title: "predio_a1bfda44"
description: "Capa vectorial abt:predio_a1bfda44 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a1bfda44"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a1bfda44)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/metadata.json"
    title: "Metadatos de abt:predio_a1bfda44 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_a1bfda44"
    alt_label:
      - "abt:predio_a1bfda44"
      - "geodatosbolivia_abt_geo_abt_predio_a1bfda44"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a1bfda44/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20043
      sha256: "c9fe5621ac3218178abefc512358499e7377508ef877171daf793bf4546e333e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a1bfda44/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47644
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005785, -17.398004, -66.993931, -17.386242]
---

# predio_a1bfda44

Capa vectorial abt:predio_a1bfda44 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_a1bfda44`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_a1bfda44`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a1bfda44)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.005785, -17.398004, -66.993931, -17.386242]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a1bfda44) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a1bfda44`).
[^metadata]: Metadatos de abt:predio_a1bfda44 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a1bfda44/datapackage.json`).
