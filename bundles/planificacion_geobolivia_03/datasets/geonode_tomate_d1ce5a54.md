---
type: "Dataset"
title: "Producción de Tomate en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al sur-este y municipios ubicados al nor-este de la zona de los Valle Cerrados.…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/metadata.json"
    title: "Metadatos de geonode:tomate_d1ce5a54 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Tomate en el Departamento de La Paz"
    alt_label:
      - "geonode:tomate_d1ce5a54"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 962144
      sha256: "c92815d59d8d636fca6fa4ffc34336185791fdf2f39ec5f0be4be5a5062c33a3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2637907
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168112
      sha256: "3a43c50d6f1cbcc2404abb55af80d9530e2ff657011b58986586a39c8965c734"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.341008, -18.046856, -66.732113, -11.849681]
---

# Producción de Tomate en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al sur-este y municipios ubicados al nor-este de la zona de los Valle Cerrados. Existen también municipios con potencial productivo en la zona de los Yungas del Norte ubicados al centro y al sur-este. En los municipios de Sapahaqui y Luribay esta el 52% de la producción departamental de tomate, son ambos municipios los mas representativos en la producción de este cultivo.

## Ficha técnica

- **Capa original:** `geonode:tomate_d1ce5a54`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-69.341008, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tomate_d1ce5a54`).
[^metadata]: Metadatos de geonode:tomate_d1ce5a54 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tomate_d1ce5a54/datapackage.json`).
