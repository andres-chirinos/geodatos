---
type: "Dataset"
title: "Municipios Afectados por Cenizas Volcán Ubinas_ Bolivia 2019"
description: "El mapa muestra los 3 municipios que fueron afectados en territorio nacional: San Andrés de Machaca, Santiago de Machaca y Catacora (departamento de La Paz), por las cenizas del volcán Ubinas ubicado en la región de Moquegua del Perú, que erupcionó este 19 julio del 2019 y donde las explosiones pro…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/metadata.json"
    title: "Metadatos de geonode:municipios_afectado_ceniza19072019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Afectados por Cenizas Volcán Ubinas_ Bolivia 2019"
    alt_label:
      - "geonode:municipios_afectado_ceniza19072019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62222
      sha256: "802c344705fae78e24c06f2b9ab7c7fc83e8abc93e9b8292986d8422f55e2d31"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114862
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44154
      sha256: "15d4c59a99673bcb92a45d86591dd248d77ae39a9363c4a69969f0848e04bdfa"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -17.49196, -68.764293, -16.651496]
---

# Municipios Afectados por Cenizas Volcán Ubinas_ Bolivia 2019

El mapa muestra los 3 municipios que fueron afectados en territorio nacional: San Andrés de Machaca, Santiago de Machaca y Catacora (departamento de La Paz), por las cenizas del volcán Ubinas ubicado en la región de Moquegua del Perú, que erupcionó este 19 julio del 2019 y donde las explosiones provocaron una columna de 5.800 metros de altura, la ceniza se esparció unos 250 kilómetros hacia el sudeste, pasando por el lago Titicaca y Mazocruz, en Puno, hasta llegar a Bolivia. Afectando aproximadamente a unas nueve comunidades de los tres municipios y al menos 670 familias, por lo que se entregaron 3.000 barbijos y 10.000 pastillas potabilizadoras fueron entregadas a familias para prevenir infecciones o problemas respiratorios. Información obtenida del Viceministerio de Defensa Civil al 23 de julio del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectado_ceniza19072019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.645246, -17.49196, -68.764293, -16.651496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectado_ceniza19072019`).
[^metadata]: Metadatos de geonode:municipios_afectado_ceniza19072019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectado_ceniza19072019/datapackage.json`).
