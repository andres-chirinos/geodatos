---
type: "Dataset"
title: "Disponibilidad de Servicios de Energía eléctrica según el Censo Agropecuario 2013, Bolivia"
description: "Información geoespacial de la disponibilidad de Servicio de Electricidad a nivel de Comunidades de Bolivia, en base a las preguntas 21 y 22 de la Boleta Censal de la Comunidad del Censo Agropecuario 2013, realizado por el Instituto Nacional de Estadística INE de septiembre a noviembre de 2013. En l…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/metadata.json"
    title: "Metadatos de geonode:electric_cna_2013_2f94c557 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Disponibilidad de Servicios de Energía eléctrica según el Censo Agropecuario 2013, Bolivia"
    alt_label:
      - "geonode:electric_cna_2013_2f94c557"
      - "geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1321478
      sha256: "5f97c54faa99e759752a7413c36fb06f14c40ec387b858454e970ed1996df233"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9536237
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 367543
      sha256: "686c57c4314680190a80df9672c2ecc745fff41805939d0f473e5af9bdc3f9f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Disponibilidad de Servicios de Energía eléctrica según el Censo Agropecuario 2013, Bolivia

Información geoespacial de la disponibilidad de Servicio de Electricidad a nivel de Comunidades de Bolivia, en base a las preguntas 21 y 22 de la Boleta Censal de la Comunidad del Censo Agropecuario 2013, realizado por el Instituto Nacional de Estadística INE de septiembre a noviembre de 2013. En la comunidad, ¿las fuentes de energía eléctrica son… red pública trifásica/red pública monofásica/motor generador/panel solar? y ¿Qué tiempo disponen de energía eléctrica?. La información geográfica estadística del INE, no es parte de los catastros urbano o rural. La ubicación georeferenciada de las comunidades que conforman las unidades territoriales actuales o pasadas es exclusivamente referencial, por tanto no tiene vigencia legal toda vez que la Ley N° 339 clasifica a los límites entre unidades territoriales en precisos e imprecisos. Información procesada en base a datos enviados al Viceministerio de Electricidad y Energías Alternativas VMEEA por el Instituto Nacional de Estadística mediante nota: INE-DGE-DICIE-0751/16 del 19 de mayo de 2016.

## Ficha técnica

- **Capa original:** `geonode:electric_cna_2013_2f94c557`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19201
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_electric_cna_2013_2f94c557`).
[^metadata]: Metadatos de geonode:electric_cna_2013_2f94c557 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_electric_cna_2013_2f94c557/datapackage.json`).
