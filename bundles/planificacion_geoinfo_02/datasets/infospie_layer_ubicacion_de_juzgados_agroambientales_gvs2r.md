---
type: "Dataset"
title: "Ubicación de Juzgados Agroambientales"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/metadata.json"
    title: "Metadatos de infospie:layer_ubicacion_de_juzgados_agroambientales_gvs2r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Juzgados Agroambientales"
    alt_label:
      - "infospie:layer_ubicacion_de_juzgados_agroambientales_gvs2r"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10882
      sha256: "e960d0c13867acbb6acfa352b7c2e6fd7d8b4822538f0531169d4c959e0ec615"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27449
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24102
      sha256: "c914d31b7aa2fc0b36ca36c946ef51b59ccc9b6db67fc48a57ae91b5ef10c17a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.763289, -22.732081, -59.75236, -11.010131]
---

# Ubicación de Juzgados Agroambientales

El mapa muestra la ubicación de los distritos agroambientales determinan la jurisdicción de cada juzgado agroambiental. Los juzgados agroambientales en Bolivia son tribunales especializados encargados de impartir justicia en materias agraria, forestal, pecuaria, ambiental, de aguas y biodiversidad, basándose en los principios de función social, integralidad, inmediatez, sustentabilidad e interculturalidad. Tienen competencia para resolver conflictos sobre el uso de recursos naturales renovables, contaminación ambiental, responsabilidad por daños ecológicos, así como sobre contratos agrarios y forestales. Una característica clave es su itinerancia, que les permite desplazarse para impartir justicia en áreas remotas o de difícil acceso. 
Elaboración propia del Ministerio de Planificación del Desarrollo en base a la información del Tribunal Agroambiental de los JUZGADOS AGROAMBIENTALES base Ley 025 del Órgano Judicial del 24 de junio de 2010

## Ficha técnica

- **Capa original:** `infospie:layer_ubicacion_de_juzgados_agroambientales_gvs2r`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-68.763289, -22.732081, -59.75236, -11.010131]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r`).
[^metadata]: Metadatos de infospie:layer_ubicacion_de_juzgados_agroambientales_gvs2r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ubicacion_de_juzgados_agroambientales_gvs2r/datapackage.json`).
