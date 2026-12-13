---
type: "Dataset"
title: "Tasa de asistencia escolar de 6 -13 años de edad de la Ciudad de El Alto por OTB's (2005)"
description: "Información geoespacial de la tasa de asistencia escolar siendo muy alta en toda la ciudad de El Alto, eso significa que la nueva generación tiene acceso a la educación, por lo menos en el ciclo básico, por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, elaborado en el estudio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/metadata.json"
    title: "Metadatos de geonode:otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de asistencia escolar de 6 -13 años de edad de la Ciudad de El Alto por OTB's (2005)"
    alt_label:
      - "geonode:otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 156808
      sha256: "0a1a2a8722ef9c670454934b9b5d0a0b99f3cee1c4d601e1b7585138d0a7cdc9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 883202
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120328
      sha256: "1f973e138a8b2f83d969c014696cb70f80255df2345fefc0db045bc43d9f708b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Tasa de asistencia escolar de 6 -13 años de edad de la Ciudad de El Alto por OTB's (2005)

Información geoespacial de la tasa de asistencia escolar siendo muy alta en toda la ciudad de El Alto, eso significa que la nueva generación tiene acceso a la educación, por lo menos en el ciclo básico, por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3`).
[^metadata]: Metadatos de geonode:otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_tasa_asistencia_escolar6_13_fa59e1a3/datapackage.json`).
