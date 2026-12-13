---
type: "Dataset"
title: "predio_1ea31bcb"
description: "Capa vectorial abt:predio_1ea31bcb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1ea31bcb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1ea31bcb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/metadata.json"
    title: "Metadatos de abt:predio_1ea31bcb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_1ea31bcb"
    alt_label:
      - "abt:predio_1ea31bcb"
      - "geodatosbolivia_abt_geo_abt_predio_1ea31bcb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1ea31bcb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5333
      sha256: "d11bf7a87b36cbf9a647ee4cc83c8ab47acf60439ba6351248a07c357de7239a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1ea31bcb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3985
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.678069, -17.533466, -65.673294, -17.529262]
---

# predio_1ea31bcb

Capa vectorial abt:predio_1ea31bcb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_1ea31bcb`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_1ea31bcb`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1ea31bcb)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.678069, -17.533466, -65.673294, -17.529262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1ea31bcb) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1ea31bcb`).
[^metadata]: Metadatos de abt:predio_1ea31bcb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1ea31bcb/datapackage.json`).
