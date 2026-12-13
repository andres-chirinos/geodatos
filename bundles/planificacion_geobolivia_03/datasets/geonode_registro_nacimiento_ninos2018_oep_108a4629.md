---
type: "Dataset"
title: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia (2018)"
description: "Información geoespacial del total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911. En cumplimiento de la disposición conte…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/metadata.json"
    title: "Metadatos de geonode:registro_nacimiento_ninos2018_oep_108a4629 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia (2018)"
    alt_label:
      - "geonode:registro_nacimiento_ninos2018_oep_108a4629"
      - "geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759214
      sha256: "ef44c66175617e83cc76bf44cd4df4c5781a2d14874561428a306ea0e9bc70d1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918655
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189673
      sha256: "f910507b88af92d63a76b7814cba2f10346f1ef65c51c71c8ec412c12ea7fded"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia (2018)

Información geoespacial del total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911. En cumplimiento de la disposición contenida en el Art. 59 p. IV de la Constitución Política del Estado, en lo que se refiere al reconocimiento del derecho a la identidad que tienen las niñas, niños y adolescentes, a través de las Oficialías de Registro Civil de los nueve departamentos de Bolivia, la fuente son los reportes de las direcciones departamentales, información obtenida de Órgano Electoral Plurinacional de Bolivia, hasta el 12 de noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:registro_nacimiento_ninos2018_oep_108a4629`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_registro_nacimiento_ninos2018_oep_108a4629`).
[^metadata]: Metadatos de geonode:registro_nacimiento_ninos2018_oep_108a4629 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_registro_nacimiento_ninos2018_oep_108a4629/datapackage.json`).
