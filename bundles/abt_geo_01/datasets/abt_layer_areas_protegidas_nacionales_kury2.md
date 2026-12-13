---
type: "Dataset"
title: "layer_areas_protegidas_nacionales_kury2"
description: "Capa vectorial abt:layer_areas_protegidas_nacionales_kury2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/metadata.json"
    title: "Metadatos de abt:layer_areas_protegidas_nacionales_kury2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_protegidas_nacionales_kury2"
    alt_label:
      - "abt:layer_areas_protegidas_nacionales_kury2"
      - "geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1631505
      sha256: "4245624c52b1557fc465345ed5d170ab97f3c53e7a099a3be87b10ec3c0fb477"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4211559
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139125
      sha256: "29b27fc8924cbdcda3b1daa4e868786fba5ee253016b64009cb51e4964094d36"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.904341, -57.454202, -11.278329]
---

# layer_areas_protegidas_nacionales_kury2

Capa vectorial abt:layer_areas_protegidas_nacionales_kury2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_protegidas_nacionales_kury2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-69.361466, -22.904341, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_nacionales_kury2`).
[^metadata]: Metadatos de abt:layer_areas_protegidas_nacionales_kury2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_nacionales_kury2/datapackage.json`).
