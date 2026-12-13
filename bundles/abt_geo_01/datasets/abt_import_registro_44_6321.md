---
type: "Dataset"
title: "import_registro_44_6321"
description: "Capa vectorial abt:import_registro_44_6321 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_registro_44_6321"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_registro_44_6321)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/metadata.json"
    title: "Metadatos de abt:import_registro_44_6321 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_registro_44_6321"
    alt_label:
      - "abt:import_registro_44_6321"
      - "geodatosbolivia_abt_geo_abt_import_registro_44_6321"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_registro_44_6321/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8488
      sha256: "87ce2f4f719c488ea57f024784cdc07626be6dac22a98fb51ab6ae16745eb27b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_registro_44_6321/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1766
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.79919, -17.164112, -64.7977, -17.163141]
---

# import_registro_44_6321

Capa vectorial abt:import_registro_44_6321 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_registro_44_6321`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_registro_44_6321`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_registro_44_6321)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.79919, -17.164112, -64.7977, -17.163141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_registro_44_6321) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_registro_44_6321`).
[^metadata]: Metadatos de abt:import_registro_44_6321 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_registro_44_6321/datapackage.json`).
