---
type: "Dataset"
title: "Distritos de los Juzgados Agroambientales"
description: "El mapa muestra la ubicación de los distritos agroambientales determinan la jurisdicción de cada juzgado agroambiental. Los juzgados agroambientales en Bolivia son tribunales especializados encargados de impartir justicia en materias agraria, forestal, pecuaria, ambiental, de aguas y biodiversidad,…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/metadata.json"
    title: "Metadatos de infospie:layer_distritos_de_los_juzgados_agroambientales_opwwu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos de los Juzgados Agroambientales"
    alt_label:
      - "infospie:layer_distritos_de_los_juzgados_agroambientales_opwwu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7987084
      sha256: "39a3d8c557cc24398086c6dc516210238745684c9d06bdb6d62245bf816935ce"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26578011
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1806047
      sha256: "204892790dac6f8091c395d70a48028df8f1fe8d4d25bbd9121025fa93fa4fa7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Distritos de los Juzgados Agroambientales

El mapa muestra la ubicación de los distritos agroambientales determinan la jurisdicción de cada juzgado agroambiental. Los juzgados agroambientales en Bolivia son tribunales especializados encargados de impartir justicia en materias agraria, forestal, pecuaria, ambiental, de aguas y biodiversidad, basándose en los principios de función social, integralidad, inmediatez, sustentabilidad e interculturalidad. Tienen competencia para resolver conflictos sobre el uso de recursos naturales renovables, contaminación ambiental, responsabilidad por daños ecológicos, así como sobre contratos agrarios y forestales. Una característica clave es su itinerancia, que les permite desplazarse para impartir justicia en áreas remotas o de difícil acceso. 
Elaboración propia del Ministerio de Planificación del Desarrollo en base a la información del Tribunal Agroambiental de los JUZGADOS AGROAMBIENTALES base Ley 025 del Órgano Judicial del 24 de junio de 2010

## Ficha técnica

- **Capa original:** `infospie:layer_distritos_de_los_juzgados_agroambientales_opwwu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 360
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu`).
[^metadata]: Metadatos de infospie:layer_distritos_de_los_juzgados_agroambientales_opwwu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distritos_de_los_juzgados_agroambientales_opwwu/datapackage.json`).
