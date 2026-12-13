---
type: "Dataset"
title: "Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz, Bolivia (2020)"
description: "Información geoespacial del perímetro del bloqueo epidemiológico que comprende a la zona de Sopocachi Bajo ubicado en la ciudad de La Paz, donde la Alcaldía ejecutará un “riguroso” control y restricciones al funcionamiento de actividades económicas para verificar el aforo y la cantidad de personas…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/metadata.json"
    title: "Metadatos de geonode:encapsulamiento_sopocachi_b_lpz_2020_288267b8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz, Bolivia (2020)"
    alt_label:
      - "geonode:encapsulamiento_sopocachi_b_lpz_2020_288267b8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5388
      sha256: "06f440e0c0042d2e31565036ef9833e93b5be04f135a73f4a748e63405f49176"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5061
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17545
      sha256: "b943c77aee7a339c4e6ab6ee73a187d893fde76aad0a9518c7d8fc280b527d2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.133824, -16.5233, -68.122585, -16.504323]
---

# Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz, Bolivia (2020)

Información geoespacial del perímetro del bloqueo epidemiológico que comprende a la zona de Sopocachi Bajo ubicado en la ciudad de La Paz, donde la Alcaldía ejecutará un “riguroso” control y restricciones al funcionamiento de actividades económicas para verificar el aforo y la cantidad de personas que ingresan a estas actividades, ya sean mercados, supermercados, farmacias, restaurantes o actividades de cualquier otra naturaleza, por un tiempo de cinco días para evitar la propagación de un rebrote COVID-19 y comienza este sábado 26 de diciembre del presente año. El control preventivo se ejercerá desde la plaza del Estudiante, avenida Landaeta, avenida 6 de Agosto, calle Abdón Saavedra, avenida Mario Mercado y calle Campos, según la decisión del Comité de Operaciones de Emergencia Municipal de La Paz (COEM), en este perímetro habrá controles de uso de barbijo y de la cédula de identidad en las actividades comerciales. Información obtenida del Gobierno Autónomo Municipal de La Paz a fecha 28 de diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:encapsulamiento_sopocachi_b_lpz_2020_288267b8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.133824, -16.5233, -68.122585, -16.504323]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8`).
[^metadata]: Metadatos de geonode:encapsulamiento_sopocachi_b_lpz_2020_288267b8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020_288267b8/datapackage.json`).
