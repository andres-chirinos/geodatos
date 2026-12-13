---
type: "Dataset"
title: "Población de mujeres económicamente activa de la Ciudad de El Alto por OTB's (2005)"
description: "Información geoespacial de la distribución de la población activa para las mujeres, mostrando más contraste con una proporción mas importante en el primer anillo y menor en la periferias, la importancia del comercio informal y del empleo doméstico en el casco antiguo como el primer anillo, explica…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/metadata.json"
    title: "Metadatos de geonode:otb_elalto_pea_mujeres_35ac5b39 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población de mujeres económicamente activa de la Ciudad de El Alto por OTB's (2005)"
    alt_label:
      - "geonode:otb_elalto_pea_mujeres_35ac5b39"
      - "geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 156573
      sha256: "d10badaf3aae8d548dfcfd9013301335f11705768f2210631245e824517f54bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 866978
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Población de mujeres económicamente activa de la Ciudad de El Alto por OTB's (2005)

Información geoespacial de la distribución de la población activa para las mujeres, mostrando más contraste con una proporción mas importante en el primer anillo y menor en la periferias, la importancia del comercio informal y del empleo doméstico en el casco antiguo como el primer anillo, explica esta diferencia de distribución, por Organizaciones Territoriales de Base - OTBs, de la Ciudad de El Alto. Elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_pea_mujeres_35ac5b39`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_otb_elalto_pea_mujeres_35ac5b39`).
[^metadata]: Metadatos de geonode:otb_elalto_pea_mujeres_35ac5b39 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_otb_elalto_pea_mujeres_35ac5b39/datapackage.json`).
