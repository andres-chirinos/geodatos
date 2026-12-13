---
type: "Dataset"
title: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia (2018)"
description: "Información geoespacial de los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico principalmente en el área rural, hasta lograr el acceso universal, a través de programas de e…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/metadata.json"
    title: "Metadatos de geonode:municipios_pevd_474bb1fe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia (2018)"
    alt_label:
      - "geonode:municipios_pevd_474bb1fe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2719332
      sha256: "99cbbf1e25effc74a5d68d153d7fd6aaf4d903ec1b843c76148cb7a5df58f0d5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6623824
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 370840
      sha256: "fef01203453269bb76f4f702c4acdf8914515f9ff0306fed9c5f90acd14664da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -21.930294, -57.940775, -9.669633]
---

# Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia (2018)

Información geoespacial de los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico principalmente en el área rural, hasta lograr el acceso universal, a través de programas de extensión de redes eléctricas en media y baja tensión, densificación de redes, sistemas fotovoltaicos, generadores eólicos, micro centrales hidroeléctricas y pico central hidroeléctricas. El 9 de julio de 2008, el gobierno aprobó el Decreto Supremo N° 29635 para crear el Programa de Electricidad para Vivir con Dignidad (PEVD), dentro del Plan Nacional de Desarrollo, dependiente del Viceministerio de Electricidad y Energías Alternativas con los objetivos de incrementar la cobertura de electricidad en las áreas rural y urbana de Bolivia, mejorar las condiciones de vida, reducir la pobreza, generar empleos y consolidar una estructura productiva, económica y social para todos los bolivianos y cumplir la meta establecida en la Agenda Patriótica 2025. Dato obtenido del PVED a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:municipios_pevd_474bb1fe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-69.644827, -21.930294, -57.940775, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_pevd_474bb1fe`).
[^metadata]: Metadatos de geonode:municipios_pevd_474bb1fe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_pevd_474bb1fe/datapackage.json`).
