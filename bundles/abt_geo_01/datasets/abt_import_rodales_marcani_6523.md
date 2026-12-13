---
type: "Dataset"
title: "import_rodales_marcani_6523"
description: "Capa vectorial abt:import_rodales_marcani_6523 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/metadata.json"
    title: "Metadatos de abt:import_rodales_marcani_6523 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_marcani_6523"
    alt_label:
      - "abt:import_rodales_marcani_6523"
      - "geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7340
      sha256: "5e84a232143ce811d4f1e361307e37cc24d902902230332a4da0084f00f8b8f9"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2980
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.610372, -19.264725, -64.606023, -19.258845]
---

# import_rodales_marcani_6523

Capa vectorial abt:import_rodales_marcani_6523 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_marcani_6523`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.610372, -19.264725, -64.606023, -19.258845]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_marcani_6523`).
[^metadata]: Metadatos de abt:import_rodales_marcani_6523 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_marcani_6523/datapackage.json`).
