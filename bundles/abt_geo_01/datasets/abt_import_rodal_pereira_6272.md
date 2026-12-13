---
type: "Dataset"
title: "import_rodal_pereira_6272"
description: "Capa vectorial abt:import_rodal_pereira_6272 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/metadata.json"
    title: "Metadatos de abt:import_rodal_pereira_6272 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal_pereira_6272"
    alt_label:
      - "abt:import_rodal_pereira_6272"
      - "geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7239
      sha256: "e9a3cd16933567b2fe8af626ad972704ee2dffbeba57780188efb7860e8b0fea"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2045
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.789725, -17.431455, -66.788378, -17.430011]
---

# import_rodal_pereira_6272

Capa vectorial abt:import_rodal_pereira_6272 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal_pereira_6272`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.789725, -17.431455, -66.788378, -17.430011]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_pereira_6272`).
[^metadata]: Metadatos de abt:import_rodal_pereira_6272 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_pereira_6272/datapackage.json`).
