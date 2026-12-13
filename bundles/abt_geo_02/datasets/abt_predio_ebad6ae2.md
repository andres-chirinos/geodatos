---
type: "Dataset"
title: "predio_ebad6ae2"
description: "Capa vectorial abt:predio_ebad6ae2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ebad6ae2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ebad6ae2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/metadata.json"
    title: "Metadatos de abt:predio_ebad6ae2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_ebad6ae2"
    alt_label:
      - "abt:predio_ebad6ae2"
      - "geodatosbolivia_abt_geo_abt_predio_ebad6ae2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ebad6ae2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70195
      sha256: "74146125e09947bc5e11ad6693994b650337bca262440ec24ff9eef9b5ab9183"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ebad6ae2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 175656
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.23215, -16.803583, -64.726619, -15.807472]
---

# predio_ebad6ae2

Capa vectorial abt:predio_ebad6ae2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_ebad6ae2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_ebad6ae2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ebad6ae2)[^archive]
- **Fecha de archivado:** `2026-11-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.23215, -16.803583, -64.726619, -15.807472]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ebad6ae2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ebad6ae2`).
[^metadata]: Metadatos de abt:predio_ebad6ae2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ebad6ae2/datapackage.json`).
