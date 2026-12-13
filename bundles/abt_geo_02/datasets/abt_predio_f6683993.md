---
type: "Dataset"
title: "predio_f6683993"
description: "Capa vectorial abt:predio_f6683993 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f6683993"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f6683993)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/metadata.json"
    title: "Metadatos de abt:predio_f6683993 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f6683993"
    alt_label:
      - "abt:predio_f6683993"
      - "geodatosbolivia_abt_geo_abt_predio_f6683993"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f6683993/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8029
      sha256: "f4bb4c5995e1acdf60bb6c888f19cb68c90a998c42503fd1aa9af075395cbc1d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f6683993/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3984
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.664333, -17.681335, -63.625146, -17.640017]
---

# predio_f6683993

Capa vectorial abt:predio_f6683993 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f6683993`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f6683993`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f6683993)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.664333, -17.681335, -63.625146, -17.640017]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f6683993) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f6683993`).
[^metadata]: Metadatos de abt:predio_f6683993 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f6683993/datapackage.json`).
