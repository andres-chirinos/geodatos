---
type: "Dataset"
title: "Área Natural de Manejo Integrado El Gran Manupare - GAM Sena"
description: "Información geográfica Área Natural de Manejo Integrado El Gran Manupare, creada mediante Ley Municipal Autonómica 009/2023 de fecha 19 de diciembre de 2023, ubicada en la jurisdicción del municipio de Sena del departamento de Pando."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/metadata.json"
    title: "Metadatos de geonode:mmaya_anmi_egm_d0133556 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado El Gran Manupare - GAM Sena"
    alt_label:
      - "geonode:mmaya_anmi_egm_d0133556"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14878
      sha256: "ea39d318c53da9ba58411d3b1ee8966c7698e8052173eac987e03d4dcd5f64fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32448
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25635
      sha256: "54f651e0dbcded494247a8f8b3f42c7b65ff9a42230ba7023085dbba05d69694"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.996262, -12.283929, -67.112193, -11.46668]
---

# Área Natural de Manejo Integrado El Gran Manupare - GAM Sena

Información geográfica Área Natural de Manejo Integrado El Gran Manupare, creada mediante Ley Municipal Autonómica 009/2023 de fecha 19 de diciembre de 2023, ubicada en la jurisdicción del municipio de Sena del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_anmi_egm_d0133556`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.996262, -12.283929, -67.112193, -11.46668]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_anmi_egm_d0133556`).
[^metadata]: Metadatos de geonode:mmaya_anmi_egm_d0133556 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_anmi_egm_d0133556/datapackage.json`).
