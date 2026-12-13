---
type: "Dataset"
title: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia"
description: "Información geoespacial de la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350. El total por departamento es: Santa Cruz de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/metadata.json"
    title: "Metadatos de geonode:registro_nacimiento_oep2017_6ff2e978 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia"
    alt_label:
      - "geonode:registro_nacimiento_oep2017_6ff2e978"
      - "geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759220
      sha256: "3e02d5cadff3d6db1927b2e9c547989fc8766c4de0eb17548543c081430fb475"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918631
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189725
      sha256: "2389976ff62a878a996337ead4ed3a38a109e5d7808a8fb9e84999d830b3dad9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia

Información geoespacial de la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350. El total por departamento es: Santa Cruz de 50.299, La Paz de 41.875, Cochabamba 35.202, Beni 13.540, Potosí 12.197, Tarija 10.327, Oruro 9.340, Chuquisaca 6.678, Pando 1.892. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de las direcciones departamentales, con datos a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:registro_nacimiento_oep2017_6ff2e978`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_oep2017_6ff2e978`).
[^metadata]: Metadatos de geonode:registro_nacimiento_oep2017_6ff2e978 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_oep2017_6ff2e978/datapackage.json`).
