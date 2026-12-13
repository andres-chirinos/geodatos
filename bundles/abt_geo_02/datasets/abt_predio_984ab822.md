---
type: "Dataset"
title: "predio_984ab822"
description: "Capa vectorial abt:predio_984ab822 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_984ab822"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_984ab822)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/metadata.json"
    title: "Metadatos de abt:predio_984ab822 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_984ab822"
    alt_label:
      - "abt:predio_984ab822"
      - "geodatosbolivia_abt_geo_abt_predio_984ab822"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_984ab822/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 395412
      sha256: "332a39149b3296c6f6b57aff272b8baa9ec3c0780dc644d07825678f3c428826"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_984ab822/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 930843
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.530868, -17.502902, -65.492329, -17.454575]
---

# predio_984ab822

Capa vectorial abt:predio_984ab822 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_984ab822`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_984ab822`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_984ab822)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-65.530868, -17.502902, -65.492329, -17.454575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_984ab822) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_984ab822`).
[^metadata]: Metadatos de abt:predio_984ab822 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_984ab822/datapackage.json`).
