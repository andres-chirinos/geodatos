---
type: "Dataset"
title: "import_barreto_7845"
description: "Capa vectorial abt:import_barreto_7845 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_barreto_7845"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_barreto_7845)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/metadata.json"
    title: "Metadatos de abt:import_barreto_7845 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_barreto_7845"
    alt_label:
      - "abt:import_barreto_7845"
      - "geodatosbolivia_abt_geo_abt_import_barreto_7845"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_barreto_7845/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7073
      sha256: "b78c78651f00c7b18869a0085de74ac7942cc0138b958686051ad8b5550c227e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_barreto_7845/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3165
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.890761, -16.952972, -64.880786, -16.950864]
---

# import_barreto_7845

Capa vectorial abt:import_barreto_7845 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_barreto_7845`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_barreto_7845`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_barreto_7845)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.890761, -16.952972, -64.880786, -16.950864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_barreto_7845) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_barreto_7845`).
[^metadata]: Metadatos de abt:import_barreto_7845 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_barreto_7845/datapackage.json`).
