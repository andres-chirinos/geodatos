---
type: "Dataset"
title: "predio_ae8985e2"
description: "Capa vectorial abt:predio_ae8985e2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ae8985e2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ae8985e2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/metadata.json"
    title: "Metadatos de abt:predio_ae8985e2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_ae8985e2"
    alt_label:
      - "abt:predio_ae8985e2"
      - "geodatosbolivia_abt_geo_abt_predio_ae8985e2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ae8985e2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4486
      sha256: "4faa40a37230b173a782b4a13198d6367519dc53200f47ea88ee6d01a338a872"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ae8985e2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6824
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.930249, -17.140193, -65.922654, -17.133767]
---

# predio_ae8985e2

Capa vectorial abt:predio_ae8985e2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_ae8985e2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_ae8985e2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ae8985e2)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.930249, -17.140193, -65.922654, -17.133767]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ae8985e2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ae8985e2`).
[^metadata]: Metadatos de abt:predio_ae8985e2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ae8985e2/datapackage.json`).
