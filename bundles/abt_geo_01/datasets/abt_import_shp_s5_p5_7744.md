---
type: "Dataset"
title: "import_shp_s5_p5_7744"
description: "Capa vectorial abt:import_shp_s5_p5_7744 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/metadata.json"
    title: "Metadatos de abt:import_shp_s5_p5_7744 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shp_s5_p5_7744"
    alt_label:
      - "abt:import_shp_s5_p5_7744"
      - "geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7568
      sha256: "d2d4675539af4eea3885c024167bcaf3b9d5fc32c93cf5e6430a093792cf6ceb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1591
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.577693, -17.651843, -63.576589, -17.65046]
---

# import_shp_s5_p5_7744

Capa vectorial abt:import_shp_s5_p5_7744 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shp_s5_p5_7744`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744)[^archive]
- **Fecha de archivado:** `2026-12-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.577693, -17.651843, -63.576589, -17.65046]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s5_p5_7744`).
[^metadata]: Metadatos de abt:import_shp_s5_p5_7744 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s5_p5_7744/datapackage.json`).
