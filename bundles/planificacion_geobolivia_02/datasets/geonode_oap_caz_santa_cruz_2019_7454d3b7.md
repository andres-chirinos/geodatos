---
type: "Dataset"
title: "Zonas Productoras de caña de Azúcar en 14 Municipios Departamento Santa Cruz, Bolivia (2019)"
description: "Información geoespacial de las áreas de cultivo de caña de azúcar identificados en los municipios de: Colpa Belgica, Cotoca, Fernandez Alonzo, La Guardia, Mineros, Montero, Okinawa Uno, Portachuelo, Saavedra, San Julian, San Pedro, Santa Cruz de la Sierra, Santa Rosa del Sara y Warnes del Departame…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/metadata.json"
    title: "Metadatos de geonode:oap_caz_santa_cruz_2019_7454d3b7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Productoras de caña de Azúcar en 14 Municipios Departamento Santa Cruz, Bolivia (2019)"
    alt_label:
      - "geonode:oap_caz_santa_cruz_2019_7454d3b7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1064211
      sha256: "111c9cdfc20c4e581c09fe9eac5cc0728697a49855882edf2ed0c90b00569145"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2348726
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328786
      sha256: "29156400350e9791a4b6bb4f8d6817182ada465fd9eb2540373af7d4c47d2d0b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698246, -18.08798, -62.768389, -16.51686]
---

# Zonas Productoras de caña de Azúcar en 14 Municipios Departamento Santa Cruz, Bolivia (2019)

Información geoespacial de las áreas de cultivo de caña de azúcar identificados en los municipios de: Colpa Belgica, Cotoca, Fernandez Alonzo, La Guardia, Mineros, Montero, Okinawa Uno, Portachuelo, Saavedra, San Julian, San Pedro, Santa Cruz de la Sierra, Santa Rosa del Sara y Warnes del Departamento de Santa Cruz. Este trabajo fue realizado con uso de imágenes satelitales y monitoreos de campo; escala. 1:50.000, consolidado de información de años 2017, 2018 y 2019. Información del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural de Tierras, a fecha 09 octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:oap_caz_santa_cruz_2019_7454d3b7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-63.698246, -18.08798, -62.768389, -16.51686]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oap_caz_santa_cruz_2019_7454d3b7`).
[^metadata]: Metadatos de geonode:oap_caz_santa_cruz_2019_7454d3b7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oap_caz_santa_cruz_2019_7454d3b7/datapackage.json`).
