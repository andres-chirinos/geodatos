---
type: "Dataset"
title: "Caminata Internacional del Qhapaq Ñan - La Paz_ Bolivia 2019"
description: "El mapa muestra el recorrido de la caminata internacional del Qhapaq Ñan donde participaran: Argentina, Bolivia Chile, Colombia, Ecuador y Perú este 20 de junio, la actividad tendrá lugar en el municipio de Desaguadero, departamento de La Paz, entre las comunidades de Azafranal, Titijoni y San Pedr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/metadata.json"
    title: "Metadatos de geonode:caminata_qhapapnan_bolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caminata Internacional del Qhapaq Ñan - La Paz_ Bolivia 2019"
    alt_label:
      - "geonode:caminata_qhapapnan_bolivia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5072
      sha256: "2ebbecb6b26973a0919c81b3c415a1b9d42cef706d6e587304a5ebb244579c20"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3365
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17569
      sha256: "2f9b842a5612fabcc7779062e2e257c5be14d87c99862d4eb903a70e7ec32bb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.024251, -16.587011, -68.991347, -16.558881]
---

# Caminata Internacional del Qhapaq Ñan - La Paz_ Bolivia 2019

El mapa muestra el recorrido de la caminata internacional del Qhapaq Ñan donde participaran: Argentina, Bolivia Chile, Colombia, Ecuador y Perú este 20 de junio, la actividad tendrá lugar en el municipio de Desaguadero, departamento de La Paz, entre las comunidades de Azafranal, Titijoni y San Pedro, en un recorrido de cuatro kilómetros. El Qhapaq Ñan, conocido como el Camino Principal Andino, fue declarado Patrimonio Mundial en la 38 Sesión del Comité de Patrimonio Mundial celebrada en Doha-Qatar, del 21 de junio de 2014. Con la caminata se pretende revalorizarlo y resaltar las culturas vivas en las comunidades que son parte de este impresionante trayecto. Información obtenida del Ministerio de Culturas y Turismo a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:caminata_qhapapnan_bolivia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.024251, -16.587011, -68.991347, -16.558881]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminata_qhapapnan_bolivia`).
[^metadata]: Metadatos de geonode:caminata_qhapapnan_bolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminata_qhapapnan_bolivia/datapackage.json`).
