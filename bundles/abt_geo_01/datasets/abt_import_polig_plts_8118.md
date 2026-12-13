---
type: "Dataset"
title: "import_polig_plts_8118"
description: "Capa vectorial abt:import_polig_plts_8118 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8118"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_8118)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/metadata.json"
    title: "Metadatos de abt:import_polig_plts_8118 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_polig_plts_8118"
    alt_label:
      - "abt:import_polig_plts_8118"
      - "geodatosbolivia_abt_geo_abt_import_polig_plts_8118"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_8118/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6273
      sha256: "05e4b01d9cdd996770b7e217be3b903921fb5882279de6aff1cc588ce1a4d6a5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_8118/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2427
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.938097, -17.765439, -64.937388, -17.764392]
---

# import_polig_plts_8118

Capa vectorial abt:import_polig_plts_8118 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_polig_plts_8118`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_polig_plts_8118`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8118)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.938097, -17.765439, -64.937388, -17.764392]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_8118) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8118`).
[^metadata]: Metadatos de abt:import_polig_plts_8118 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8118/datapackage.json`).
