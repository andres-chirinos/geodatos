---
type: "Dataset"
title: "import_pgibt_40"
description: "Capa vectorial abt:import_pgibt_40 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgibt_40"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pgibt_40)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/metadata.json"
    title: "Metadatos de abt:import_pgibt_40 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pgibt_40"
    alt_label:
      - "abt:import_pgibt_40"
      - "geodatosbolivia_abt_geo_abt_import_pgibt_40"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgibt_40/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1480395
      sha256: "1eb6fb0bbce953e798229715347411c7ecfba1bc5d4f91e511ed9035b3eb89ff"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgibt_40/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3225249
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgibt_40/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88182
      sha256: "dd2dba840ff0ef5c488512eed64acd1918b8a5654ff4ae04fce524e3ebf5fab9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.35486, -22.16486, -59.38269, -10.158414]
---

# import_pgibt_40

Capa vectorial abt:import_pgibt_40 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pgibt_40`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pgibt_40`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgibt_40)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.35486, -22.16486, -59.38269, -10.158414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pgibt_40) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgibt_40`).
[^metadata]: Metadatos de abt:import_pgibt_40 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgibt_40/datapackage.json`).
