---
type: "Dataset"
title: "Municipios Afectados por Cenizas Volcán Ubinas, Bolivia (2019)"
description: "Información geoespacial de los 3 municipios que fueron afectados en territorio nacional: San Andrés de Machaca, Santiago de Machaca y Catacora (departamento de La Paz), por las cenizas del volcán Ubinas ubicado en la región de Moquegua del Perú, que erupcionó este 19 julio del 2019 y donde las expl…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/metadata.json"
    title: "Metadatos de geonode:municipios_afectado_ceniza19072019_5f0e2db4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Afectados por Cenizas Volcán Ubinas, Bolivia (2019)"
    alt_label:
      - "geonode:municipios_afectado_ceniza19072019_5f0e2db4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42877
      sha256: "42080db5efbece94d19acfb7d225bb98a2a3a8e223605dadf7759ea041aaf4d6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114901
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44154
      sha256: "15d4c59a99673bcb92a45d86591dd248d77ae39a9363c4a69969f0848e04bdfa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -17.49196, -68.764293, -16.651496]
---

# Municipios Afectados por Cenizas Volcán Ubinas, Bolivia (2019)

Información geoespacial de los 3 municipios que fueron afectados en territorio nacional: San Andrés de Machaca, Santiago de Machaca y Catacora (departamento de La Paz), por las cenizas del volcán Ubinas ubicado en la región de Moquegua del Perú, que erupcionó este 19 julio del 2019 y donde las explosiones provocaron una columna de 5.800 metros de altura, la ceniza se esparció unos 250 kilómetros hacia el sudeste, pasando por el lago Titicaca y Mazocruz, en Puno, hasta llegar a Bolivia. Afectando aproximadamente a unas nueve comunidades de los tres municipios y al menos 670 familias, por lo que se entregaron 3.000 barbijos y 10.000 pastillas potabilizadoras fueron entregadas a familias para prevenir infecciones o problemas respiratorios. Información obtenida del Viceministerio de Defensa Civil al 23 de julio del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectado_ceniza19072019_5f0e2db4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.645246, -17.49196, -68.764293, -16.651496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectado_ceniza19072019_5f0e2db4`).
[^metadata]: Metadatos de geonode:municipios_afectado_ceniza19072019_5f0e2db4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectado_ceniza19072019_5f0e2db4/datapackage.json`).
