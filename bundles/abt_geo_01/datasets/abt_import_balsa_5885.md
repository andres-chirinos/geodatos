---
type: "Dataset"
title: "import_balsa_5885"
description: "Capa vectorial abt:import_balsa_5885 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_balsa_5885"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_balsa_5885)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/metadata.json"
    title: "Metadatos de abt:import_balsa_5885 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-17T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_balsa_5885"
    alt_label:
      - "abt:import_balsa_5885"
      - "geodatosbolivia_abt_geo_abt_import_balsa_5885"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_balsa_5885/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6321
      sha256: "761f746f8ec3e6315b8fc06860af768b956e4da0d068dde2dbc9d245e633f66d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_balsa_5885/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1329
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.142972, -16.787159, -65.140917, -16.784995]
---

# import_balsa_5885

Capa vectorial abt:import_balsa_5885 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_balsa_5885`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_balsa_5885`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_balsa_5885)[^archive]
- **Fecha de archivado:** `2026-11-17`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.142972, -16.787159, -65.140917, -16.784995]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_balsa_5885) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_balsa_5885`).
[^metadata]: Metadatos de abt:import_balsa_5885 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_balsa_5885/datapackage.json`).
