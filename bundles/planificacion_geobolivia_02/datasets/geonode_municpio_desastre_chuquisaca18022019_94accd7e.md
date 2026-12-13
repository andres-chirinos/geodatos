---
type: "Dataset"
title: "Municipios en Zona de Desastre, Departamento Chuquisaca a 18 febrero 2019, Bolivia"
description: "Información geoespacial de los 9 municipios declarados en Zona de Desastre en el Departamento de Chuquisaca hasta la fecha del 18 de febrero del presente, a consecuencia de los fenómenos naturales, principalmente las fuertes lluvias y riadas. Estos municipios son: Huacaya, Camargo, El Villar, Culpi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/metadata.json"
    title: "Metadatos de geonode:municpio_desastre_chuquisaca18022019_94accd7e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios en Zona de Desastre, Departamento Chuquisaca a 18 febrero 2019, Bolivia"
    alt_label:
      - "geonode:municpio_desastre_chuquisaca18022019_94accd7e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 246000
      sha256: "0d3a631458a6417ad63aae7abda9c823b293fc685fb0c3d61bdc7a5852cdf63b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 491357
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63429
      sha256: "fec1c493835c1f4eb4d3fd188065d3ca86129e3a827a6e77c48fce6ffd17bdf4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.441657, -21.517323, -63.405919, -19.058309]
---

# Municipios en Zona de Desastre, Departamento Chuquisaca a 18 febrero 2019, Bolivia

Información geoespacial de los 9 municipios declarados en Zona de Desastre en el Departamento de Chuquisaca hasta la fecha del 18 de febrero del presente, a consecuencia de los fenómenos naturales, principalmente las fuertes lluvias y riadas. Estos municipios son: Huacaya, Camargo, El Villar, Culpina, Las Carreras, Villa Charcas, Yamparáez, Icla y Padilla, que tienen 184 comunidades y 7.159 familias damnificadas. Mientras que en los 15 municipios en emergencia existen 426 comunidades y 10.152 familias fueron afectadas, 7.565 hectáreas de terreno cultivables perdidos. La Gobernación de Chuquisaca cuenta con Bs 12 millones presupuestados para atender riesgos en 2019. Información obtenida del Gobierno Autónomo Departamental de Chuquisaca, a fecha 19 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municpio_desastre_chuquisaca18022019_94accd7e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-65.441657, -21.517323, -63.405919, -19.058309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municpio_desastre_chuquisaca18022019_94accd7e`).
[^metadata]: Metadatos de geonode:municpio_desastre_chuquisaca18022019_94accd7e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municpio_desastre_chuquisaca18022019_94accd7e/datapackage.json`).
