---
type: "Dataset"
title: "predio_72cc3f63"
description: "Capa vectorial abt:predio_72cc3f63 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_72cc3f63"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_72cc3f63)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/metadata.json"
    title: "Metadatos de abt:predio_72cc3f63 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_72cc3f63"
    alt_label:
      - "abt:predio_72cc3f63"
      - "geodatosbolivia_abt_geo_abt_predio_72cc3f63"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_72cc3f63/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5397
      sha256: "4dc98d5f3e40bc40424e28abe196cfec8ac2370dc86521dbcf0cb04571d5cc66"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_72cc3f63/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3654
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.581596, -17.804907, -65.57997, -17.802747]
---

# predio_72cc3f63

Capa vectorial abt:predio_72cc3f63 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_72cc3f63`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_72cc3f63`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_72cc3f63)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.581596, -17.804907, -65.57997, -17.802747]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_72cc3f63) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_72cc3f63`).
[^metadata]: Metadatos de abt:predio_72cc3f63 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_72cc3f63/datapackage.json`).
