---
type: "Dataset"
title: "Declaratoria de Emergencia Nacional por Fenómenos Climáticos al 07 abril 2019, Bolivia"
description: "Información geoespacial de los 5 departamentos (La Paz, Chuquisaca, Santa Cruz, Cochabamba y Potosí) declarados en emergencia y desastre a causa de los fenómenos climáticos, que cuentan con decretos departamentales y ley departamental, lo que originó la promulgación del decreto supremo Nro. 3812, d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/metadata.json"
    title: "Metadatos de geonode:declaratoria_emergencia_5depto_2019_651601cf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Declaratoria de Emergencia Nacional por Fenómenos Climáticos al 07 abril 2019, Bolivia"
    alt_label:
      - "geonode:declaratoria_emergencia_5depto_2019_651601cf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1760051
      sha256: "ea9d09928515b3efd41205e0bc560cd39797e88968e82f45270c4d1914fa0ac3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919634
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198198
      sha256: "4b0eb0c3af7b63b6782386820d928e635e29c416f75c6896f1cb9f3f723725bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Declaratoria de Emergencia Nacional por Fenómenos Climáticos al 07 abril 2019, Bolivia

Información geoespacial de los 5 departamentos (La Paz, Chuquisaca, Santa Cruz, Cochabamba y Potosí) declarados en emergencia y desastre a causa de los fenómenos climáticos, que cuentan con decretos departamentales y ley departamental, lo que originó la promulgación del decreto supremo Nro. 3812, del 27 de febrero del 2019, declarando Situación de Emergencia Nacional por la presencia de fenómenos climáticos adversos, por causa de desbordes de ríos, inundaciones, intensas lluvias con descargas eléctricas, granizadas, heladas y fuertes vientos, hasta la fecha 07 de abril del presente año en todo el territorio nacional se tiene: 71.108 familias perjudicadas, de las que 47.425 están afectadas y 23.683 damnificadas, además 33.359 hectáreas de cultivos están destruidas, 182 viviendas colapsadas, 34 personas fallecidas y 26 desaparecidas. Información obtenida del reporte diario nacional de alerta y afectación Nº 74 del Viceministerio de Defensa Civil, abril del 2019.

## Ficha técnica

- **Capa original:** `geonode:declaratoria_emergencia_5depto_2019_651601cf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_declaratoria_emergencia_5depto_2019_651601cf`).
[^metadata]: Metadatos de geonode:declaratoria_emergencia_5depto_2019_651601cf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_declaratoria_emergencia_5depto_2019_651601cf/datapackage.json`).
