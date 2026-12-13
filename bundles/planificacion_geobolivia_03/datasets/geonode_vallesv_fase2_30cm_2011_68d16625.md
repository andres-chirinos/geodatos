---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles V - Fase 2, (2011)"
description: "Cobertura de fotografías aéreas de la región de los valles, correspondiente a a las provincias Oropeza, Yamparaez, Zudañes y Azurduy del Departamento de Chuquisaca y Campero del Departamento de Cochabamba, capturadas en el año 2011 por la fase 2 del vuelo aerofotogramétrico (Region Valles V) con un…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/metadata.json"
    title: "Metadatos de geonode:vallesv_fase2_30cm_2011_68d16625 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles V - Fase 2, (2011)"
    alt_label:
      - "geonode:vallesv_fase2_30cm_2011_68d16625"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35541
      sha256: "b308c798e95f0527796f1a3626b7f6f5409e489168219db0fbee53544d0928d8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 401530
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40150
      sha256: "fc93149424a29a22bb1be0cac8ca86c7decf330262b2cc269c4fa577d24fa8ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.424251, -20.170163, -64.44116, -18.402201]
---

# Mosaico de fotografias aereas Region Valles V - Fase 2, (2011)

Cobertura de fotografías aéreas de la región de los valles, correspondiente a a las provincias Oropeza, Yamparaez, Zudañes y Azurduy del Departamento de Chuquisaca y Campero del Departamento de Cochabamba, capturadas en el año 2011 por la fase 2 del vuelo aerofotogramétrico (Region Valles V) con una resolución espacial de 30 centímetros. Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesv_fase2_30cm_2011_68d16625`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 321
- **Extensión WGS84:** `[-65.424251, -20.170163, -64.44116, -18.402201]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesv_fase2_30cm_2011_68d16625`).
[^metadata]: Metadatos de geonode:vallesv_fase2_30cm_2011_68d16625 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesv_fase2_30cm_2011_68d16625/datapackage.json`).
