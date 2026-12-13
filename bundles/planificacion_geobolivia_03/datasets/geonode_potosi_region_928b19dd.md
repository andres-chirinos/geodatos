---
type: "Dataset"
title: "Regiones del Departamento de Potosí (2018)"
description: "Información geoespacial de las 4 regiones del departamento de Potosí que son: Norte, Centro, Sur y Sudoeste, conformado por 40 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus difer…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/metadata.json"
    title: "Metadatos de geonode:potosi_region_928b19dd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Potosí (2018)"
    alt_label:
      - "geonode:potosi_region_928b19dd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 747683
      sha256: "f7148ca0de2e1091455ce257d34c858d75f0589a28f18144a3a9b0a2e67f7520"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1893739
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102641
      sha256: "b974c121f2f700be1cf9e3d5aa3020282cda46c92529c01d9f2463b546230eb2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.773873, -22.906568, -64.714387, -17.807111]
---

# Regiones del Departamento de Potosí (2018)

Información geoespacial de las 4 regiones del departamento de Potosí que son: Norte, Centro, Sur y Sudoeste, conformado por 40 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Dato obtenido de la Asociación de Municipalidades de Potosi (AMDEPO) a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:potosi_region_928b19dd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.773873, -22.906568, -64.714387, -17.807111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potosi_region_928b19dd`).
[^metadata]: Metadatos de geonode:potosi_region_928b19dd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potosi_region_928b19dd/datapackage.json`).
