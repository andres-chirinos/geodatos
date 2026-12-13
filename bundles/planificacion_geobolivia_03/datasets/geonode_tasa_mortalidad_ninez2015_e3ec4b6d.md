---
type: "Dataset"
title: "Tasa de Mortalidad en la Niñez 2010-2015"
description: "Información geoespacial del número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. Solo 4 departamentos presentan porcentajes bajos menores a 42%, existe una reducción en relación a la Tasa de Mortalidad en la Niñez pe…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/metadata.json"
    title: "Metadatos de geonode:tasa_mortalidad_ninez2015_e3ec4b6d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Mortalidad en la Niñez 2010-2015"
    alt_label:
      - "geonode:tasa_mortalidad_ninez2015_e3ec4b6d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450439
      sha256: "baa4d87788d70bcad19be1c21e32201b8e945c8e4aa0b06f1be8ce3be4ba5c58"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248624
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180067
      sha256: "7594bfcecf07369d946556ded2f039e475333712511b94a3a0f3023822519dfe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Mortalidad en la Niñez 2010-2015

Información geoespacial del número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. Solo 4 departamentos presentan porcentajes bajos menores a 42%, existe una reducción en relación a la Tasa de Mortalidad en la Niñez periodo 2000-2010. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según Sexo y Grupos de Edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `geonode:tasa_mortalidad_ninez2015_e3ec4b6d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_ninez2015_e3ec4b6d`).
[^metadata]: Metadatos de geonode:tasa_mortalidad_ninez2015_e3ec4b6d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_ninez2015_e3ec4b6d/datapackage.json`).
