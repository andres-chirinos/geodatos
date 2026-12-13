---
type: "Dataset"
title: "Límites municipales de Bolivia (339 municipios) (2015)"
description: "Información geoespacial de los límites político administrativos de 339 municipios, entidades subnacionales menores en las que se subdividen los departamentos del territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/metadata.json"
    title: "Metadatos de geonode:municipios339_07191289 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites municipales de Bolivia (339 municipios) (2015)"
    alt_label:
      - "geonode:municipios339_07191289"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6445844
      sha256: "daad217f6a2629c8cc3f60715d52d09d1249d657844697f5b331c6353464b96f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21895008
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1220915
      sha256: "d32291f78449c39cba3bbfc6273df6d97b413a1675b787be2e791d31a0914502"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Límites municipales de Bolivia (339 municipios) (2015)

Información geoespacial de los límites político administrativos de 339 municipios, entidades subnacionales menores en las que se subdividen los departamentos del territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial y desde el 4 de abril de 2010, cuentan con autonomía reconocida a nivel ejecutivo y legislativo pero no judicial. Información puesta a disposición por el Ministerio de Autonomías con datos actualizados a abril de 2015.

## Ficha técnica

- **Capa original:** `geonode:municipios339_07191289`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios339_07191289`).
[^metadata]: Metadatos de geonode:municipios339_07191289 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios339_07191289/datapackage.json`).
