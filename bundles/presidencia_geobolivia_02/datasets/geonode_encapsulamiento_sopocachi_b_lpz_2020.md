---
type: "Dataset"
title: "Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz_ Bolivia 2020"
description: "El mapa muestra el perímetro del bloqueo epidemiológico que comprende a la zona de Sopocachi Bajo ubicado en la ciudad de La Paz, donde la Alcaldía ejecutará un “riguroso” control y restricciones al funcionamiento de actividades económicas para verificar el aforo y la cantidad de personas que ingre…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/metadata.json"
    title: "Metadatos de geonode:encapsulamiento_sopocachi_b_lpz_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz_ Bolivia 2020"
    alt_label:
      - "geonode:encapsulamiento_sopocachi_b_lpz_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5792
      sha256: "f94cafc83787cc895c9ed445d81a13e669532f4bdf378d22a78f40c8990a3dc3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5048
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17545
      sha256: "b943c77aee7a339c4e6ab6ee73a187d893fde76aad0a9518c7d8fc280b527d2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.133824, -16.5233, -68.122585, -16.504323]
---

# Perímetro de Bloqueo Epidemiológico (COVID-19) Sopocachi en la Ciudad de La Paz_ Bolivia 2020

El mapa muestra el perímetro del bloqueo epidemiológico que comprende a la zona de Sopocachi Bajo ubicado en la ciudad de La Paz, donde la Alcaldía ejecutará un “riguroso” control y restricciones al funcionamiento de actividades económicas para verificar el aforo y la cantidad de personas que ingresan a estas actividades, ya sean mercados, supermercados, farmacias, restaurantes o actividades de cualquier otra naturaleza, por un tiempo de cinco días para evitar la propagación de un rebrote COVID-19 y comienza este sábado 26 de diciembre del presente año. El control preventivo se ejercerá desde la plaza del Estudiante, avenida Landaeta, avenida 6 de Agosto, calle Abdón Saavedra, avenida Mario Mercado y calle Campos, según la decisión del Comité de Operaciones de Emergencia Municipal de La Paz (COEM), en este perímetro habrá controles de uso de barbijo y de la cédula de identidad en las actividades comerciales. Información obtenida del Gobierno Autónomo Municipal de La Paz a fecha 28 de diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:encapsulamiento_sopocachi_b_lpz_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.133824, -16.5233, -68.122585, -16.504323]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_encapsulamiento_sopocachi_b_lpz_2020`).
[^metadata]: Metadatos de geonode:encapsulamiento_sopocachi_b_lpz_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_encapsulamiento_sopocachi_b_lpz_2020/datapackage.json`).
