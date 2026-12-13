---
type: "Dataset"
title: "predio_e305e0cb"
description: "Capa vectorial abt:predio_e305e0cb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e305e0cb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e305e0cb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/metadata.json"
    title: "Metadatos de abt:predio_e305e0cb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_e305e0cb"
    alt_label:
      - "abt:predio_e305e0cb"
      - "geodatosbolivia_abt_geo_abt_predio_e305e0cb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e305e0cb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7827
      sha256: "92da4efbd091ff7a3fae4cc8698e7f15c8c9706f00aca6dde22b9850c2fa205f"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e305e0cb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10634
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.61157, -19.265694, -64.605059, -19.255548]
---

# predio_e305e0cb

Capa vectorial abt:predio_e305e0cb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_e305e0cb`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_e305e0cb`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e305e0cb)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.61157, -19.265694, -64.605059, -19.255548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e305e0cb) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e305e0cb`).
[^metadata]: Metadatos de abt:predio_e305e0cb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e305e0cb/datapackage.json`).
