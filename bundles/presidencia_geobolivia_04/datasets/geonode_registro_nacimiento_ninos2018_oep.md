---
type: "Dataset"
title: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños_ Bolivia 2018"
description: "El mapa muestra el total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911. En cumplimiento de la disposición contenida en e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/metadata.json"
    title: "Metadatos de geonode:registro_nacimiento_ninos2018_oep en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños_ Bolivia 2018"
    alt_label:
      - "geonode:registro_nacimiento_ninos2018_oep"
      - "geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2400938
      sha256: "c892b37c015c9740f984b3236ef9cb8346a2795f91add41c5826c158064089cd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918538
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189673
      sha256: "f910507b88af92d63a76b7814cba2f10346f1ef65c51c71c8ec412c12ea7fded"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Inscripciones y Certificaciones Gratuitas de Niñas y Niños_ Bolivia 2018

El mapa muestra el total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911. En cumplimiento de la disposición contenida en el Art. 59 p. IV de la Constitución Política del Estado, en lo que se refiere al reconocimiento del derecho a la identidad que tienen las niñas, niños y adolescentes, a través de las Oficialías de Registro Civil de los nueve departamentos de Bolivia, la fuente son los reportes de las direcciones departamentales, información obtenida de Órgano Electoral Plurinacional de Bolivia, hasta el 12 de noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:registro_nacimiento_ninos2018_oep`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_ninos2018_oep`).
[^metadata]: Metadatos de geonode:registro_nacimiento_ninos2018_oep en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_ninos2018_oep/datapackage.json`).
