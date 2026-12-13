---
type: "Dataset"
title: "Caminata Internacional del Qhapaq Ñan - La Paz, Bolivia (2019)"
description: "Información geoespacial del recorrido de la caminata internacional del Qhapaq Ñan donde participaran: Argentina, Bolivia Chile, Colombia, Ecuador y Perú este 20 de junio, la actividad tendrá lugar en el municipio de Desaguadero, departamento de La Paz, entre las comunidades de Azafranal, Titijoni y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/metadata.json"
    title: "Metadatos de geonode:caminata_qhapapnan_bolivia_7dc79f3d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caminata Internacional del Qhapaq Ñan - La Paz, Bolivia (2019)"
    alt_label:
      - "geonode:caminata_qhapapnan_bolivia_7dc79f3d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4805
      sha256: "bb43d3d80484e351e07effefa7cb51a387351bb6fe0b37a976877ac86ab49185"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3378
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17569
      sha256: "2f9b842a5612fabcc7779062e2e257c5be14d87c99862d4eb903a70e7ec32bb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.024251, -16.587011, -68.991347, -16.558881]
---

# Caminata Internacional del Qhapaq Ñan - La Paz, Bolivia (2019)

Información geoespacial del recorrido de la caminata internacional del Qhapaq Ñan donde participaran: Argentina, Bolivia Chile, Colombia, Ecuador y Perú este 20 de junio, la actividad tendrá lugar en el municipio de Desaguadero, departamento de La Paz, entre las comunidades de Azafranal, Titijoni y San Pedro, en un recorrido de cuatro kilómetros. El Qhapaq Ñan, conocido como el Camino Principal Andino, fue declarado Patrimonio Mundial en la 38 Sesión del Comité de Patrimonio Mundial celebrada en Doha-Qatar, del 21 de junio de 2014. Con la caminata se pretende revalorizarlo y resaltar las culturas vivas en las comunidades que son parte de este impresionante trayecto. Información obtenida del Ministerio de Culturas y Turismo a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:caminata_qhapapnan_bolivia_7dc79f3d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.024251, -16.587011, -68.991347, -16.558881]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caminata_qhapapnan_bolivia_7dc79f3d`).
[^metadata]: Metadatos de geonode:caminata_qhapapnan_bolivia_7dc79f3d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caminata_qhapapnan_bolivia_7dc79f3d/datapackage.json`).
