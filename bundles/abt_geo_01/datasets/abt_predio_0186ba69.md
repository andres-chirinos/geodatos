---
type: "Dataset"
title: "predio_0186ba69"
description: "Capa vectorial abt:predio_0186ba69 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0186ba69"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0186ba69)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/metadata.json"
    title: "Metadatos de abt:predio_0186ba69 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_0186ba69"
    alt_label:
      - "abt:predio_0186ba69"
      - "geodatosbolivia_abt_geo_abt_predio_0186ba69"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0186ba69/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7135
      sha256: "4d5a665ce377b17340cd212b581ba98ac4f03dfbb3d80ce9cfde1bbaf7d5ae15"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0186ba69/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1355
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.577303, -17.706602, -63.566818, -17.690108]
---

# predio_0186ba69

Capa vectorial abt:predio_0186ba69 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_0186ba69`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_0186ba69`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0186ba69)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.577303, -17.706602, -63.566818, -17.690108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0186ba69) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0186ba69`).
[^metadata]: Metadatos de abt:predio_0186ba69 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0186ba69/datapackage.json`).
