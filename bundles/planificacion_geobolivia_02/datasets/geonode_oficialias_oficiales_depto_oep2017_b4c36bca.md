---
type: "Dataset"
title: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia (2017)"
description: "Información geoespacial de la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, las oficialías de Registro Civil, es la instancia operativa del Servicio del Registro Cívico (SERECI), a través del cual el Estado da fe sobre los hechos vitales y actos jurídicos, sujetos a r…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/metadata.json"
    title: "Metadatos de geonode:oficialias_oficiales_depto_oep2017_b4c36bca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia (2017)"
    alt_label:
      - "geonode:oficialias_oficiales_depto_oep2017_b4c36bca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759482
      sha256: "39d4699c7c9842d1446195c26a3cbfe4f1c8a4a39076168a46c75b7fec28f05e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918981
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 192690
      sha256: "e7e0198596a4e71e2eb4067a58d9f737947caeed864bdd4406d9c8a9cde1a0c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia (2017)

Información geoespacial de la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, las oficialías de Registro Civil, es la instancia operativa del Servicio del Registro Cívico (SERECI), a través del cual el Estado da fe sobre los hechos vitales y actos jurídicos, sujetos a registro, de personas naturales. El Oficial del Registro Civil, es la persona legalmente designada, que da fe de los hechos vitales y actos jurídicos del Registro Civil de las personas naturales, por el Estado, a través del Órgano Electoral Plurinacional, y la ejerce de forma privada, bajo dependencia funcional y operativa del SERECI. Cantidad total de Oficialías de Registro es 1.105 y la cantidad de Oficiales de Registro Civil es 1.208. De los 339 municipios del país solo 276 tienen Oficiales de Registro Civil (ORC) y 63 sin ORC. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de la unidad de inspectoría general del SERECI Nacional, a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:oficialias_oficiales_depto_oep2017_b4c36bca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficialias_oficiales_depto_oep2017_b4c36bca`).
[^metadata]: Metadatos de geonode:oficialias_oficiales_depto_oep2017_b4c36bca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficialias_oficiales_depto_oep2017_b4c36bca/datapackage.json`).
