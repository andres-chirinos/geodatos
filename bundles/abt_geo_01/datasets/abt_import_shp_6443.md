---
type: "Dataset"
title: "import_shp_6443"
description: "Capa vectorial abt:import_shp_6443 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_6443"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_6443)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/metadata.json"
    title: "Metadatos de abt:import_shp_6443 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shp_6443"
    alt_label:
      - "abt:import_shp_6443"
      - "geodatosbolivia_abt_geo_abt_import_shp_6443"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_6443/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12034
      sha256: "3484fbe14aa84551d9992c5a9f83048bb392b8b172ff3569f7fd7506eca6c318"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_6443/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27547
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.594237, -17.562197, -65.585914, -17.551641]
---

# import_shp_6443

Capa vectorial abt:import_shp_6443 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shp_6443`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shp_6443`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_6443)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-65.594237, -17.562197, -65.585914, -17.551641]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_6443) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_6443`).
[^metadata]: Metadatos de abt:import_shp_6443 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_6443/datapackage.json`).
