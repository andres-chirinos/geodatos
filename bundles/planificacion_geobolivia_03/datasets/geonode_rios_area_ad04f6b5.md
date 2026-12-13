---
type: "Dataset"
title: "Ríos área de Bolivia (2002)"
description: "Información geoespacia de la distribución y características hidrológicas de los ríos Mamore, río Madera, río Madre de Dios, río Beni, río Itenez y el río Pilcomayo que se encuentran entre los departamento de Pando, Beni, Santa Cruz y Tarija del territorio boliviano. Elaborado por la Unidad de Orden…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/metadata.json"
    title: "Metadatos de geonode:rios_area_ad04f6b5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos área de Bolivia (2002)"
    alt_label:
      - "geonode:rios_area_ad04f6b5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 245967
      sha256: "850ffb9c890a7b7336cc76f2f5e828bdac621496ca334674dd0ab006ac5e2b6b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 465482
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62487
      sha256: "ed90b46c63dce5cc62aac12d555c3034bc3314ce8a21196300fd123d6aa98146"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.655441, -22.260321, -60.411489, -9.654611]
---

# Ríos área de Bolivia (2002)

Información geoespacia de la distribución y características hidrológicas de los ríos Mamore, río Madera, río Madre de Dios, río Beni, río Itenez y el río Pilcomayo que se encuentran entre los departamento de Pando, Beni, Santa Cruz y Tarija del territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rios_area_ad04f6b5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.655441, -22.260321, -60.411489, -9.654611]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_area_ad04f6b5`).
[^metadata]: Metadatos de geonode:rios_area_ad04f6b5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_area_ad04f6b5/datapackage.json`).
