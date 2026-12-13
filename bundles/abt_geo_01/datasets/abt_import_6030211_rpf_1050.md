---
type: "Dataset"
title: "import__6030211_rpf_1050"
description: "Capa vectorial abt:import__6030211_rpf_1050 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/metadata.json"
    title: "Metadatos de abt:import__6030211_rpf_1050 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import__6030211_rpf_1050"
    alt_label:
      - "abt:import__6030211_rpf_1050"
      - "geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2551436
      sha256: "501552156afefaaaf56f0d2ef4f07aaf9fbd0487c2c6aaf65e80fb774c374e10"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11174059
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221315
      sha256: "483701e23cdda8f1ea9a4788a45f9d8cf07da901d023f2da7e615c67accd490f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.089599, -22.492069, -58.854761, -13.680923]
---

# import__6030211_rpf_1050

Capa vectorial abt:import__6030211_rpf_1050 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import__6030211_rpf_1050`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7306
- **Extensión WGS84:** `[-69.089599, -22.492069, -58.854761, -13.680923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_6030211_rpf_1050`).
[^metadata]: Metadatos de abt:import__6030211_rpf_1050 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_6030211_rpf_1050/datapackage.json`).
