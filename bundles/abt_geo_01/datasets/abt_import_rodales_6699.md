---
type: "Dataset"
title: "import_rodales_6699"
description: "Capa vectorial abt:import_rodales_6699 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6699"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6699)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/metadata.json"
    title: "Metadatos de abt:import_rodales_6699 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_6699"
    alt_label:
      - "abt:import_rodales_6699"
      - "geodatosbolivia_abt_geo_abt_import_rodales_6699"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6699/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10022
      sha256: "50ee31cd405e1d265f941c3f2184a386a28f7d511fded68830188278d7dd7d61"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6699/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9157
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.91573, -17.061886, -66.896509, -17.048453]
---

# import_rodales_6699

Capa vectorial abt:import_rodales_6699 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_6699`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_6699`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6699)[^archive]
- **Fecha de archivado:** `2026-11-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.91573, -17.061886, -66.896509, -17.048453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6699) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6699`).
[^metadata]: Metadatos de abt:import_rodales_6699 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6699/datapackage.json`).
