---
type: "Dataset"
title: "layer_areas_protegidas_departamentales__uteyn"
description: "Capa vectorial abt:layer_areas_protegidas_departamentales__uteyn de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/metadata.json"
    title: "Metadatos de abt:layer_areas_protegidas_departamentales__uteyn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_protegidas_departamentales__uteyn"
    alt_label:
      - "abt:layer_areas_protegidas_departamentales__uteyn"
      - "geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 234514
      sha256: "fe8fc6f8045f3023e5d7951ce762745b5b54fdddbef32b8ee905423a367cd534"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 526636
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66851
      sha256: "ca1d06a43184e577ddc32ce99bd289cace34119a6097cc222117e69d0b9177e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.258508, -21.898384, -58.959633, -9.667979]
---

# layer_areas_protegidas_departamentales__uteyn

Capa vectorial abt:layer_areas_protegidas_departamentales__uteyn de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_protegidas_departamentales__uteyn`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.258508, -21.898384, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_protegidas_departamentales_uteyn`).
[^metadata]: Metadatos de abt:layer_areas_protegidas_departamentales__uteyn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_protegidas_departamentales_uteyn/datapackage.json`).
