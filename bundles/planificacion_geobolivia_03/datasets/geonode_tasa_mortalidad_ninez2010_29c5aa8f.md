---
type: "Dataset"
title: "Tasa de Mortalidad en la Niñez 2000-2010, Bolivia"
description: "Información geoespacial del número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. El departamento de Potosí tiene el porcentaje más alto, seguido por Oruro, Cochabamba y Chuquisaca. Elaborado con datos del Instituto N…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/metadata.json"
    title: "Metadatos de geonode:tasa_mortalidad_ninez2010_29c5aa8f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Mortalidad en la Niñez 2000-2010, Bolivia"
    alt_label:
      - "geonode:tasa_mortalidad_ninez2010_29c5aa8f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450436
      sha256: "9da0c2fe94bb0e73dfe301c9b47fd971f9fd7ca7b57846252705df09edef2f35"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248626
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180016
      sha256: "cf9b492317ea5257410d41feb5811c99a990a61176b231f1357d00c4fe747973"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Mortalidad en la Niñez 2000-2010, Bolivia

Información geoespacial del número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. El departamento de Potosí tiene el porcentaje más alto, seguido por Oruro, Cochabamba y Chuquisaca. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según Sexo y Grupos de Edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `geonode:tasa_mortalidad_ninez2010_29c5aa8f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2010_29c5aa8f`).
[^metadata]: Metadatos de geonode:tasa_mortalidad_ninez2010_29c5aa8f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2010_29c5aa8f/datapackage.json`).
