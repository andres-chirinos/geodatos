---
type: "Dataset"
title: "Amenaza de inundación en la Cuenca Coroico"
description: "El mapa muestra la amenaza de inundación en la Cuenca Coroico. El mapa de inundación identifica las siguientes comunidades o poblaciones como posibles áreas afectados por inundaciones: Tomachi, Uyapi, San Juanito, Challanta Pampa, San José de Pelera, Candelaria y Carura. Todas estas localidades est…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de inundación en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1555725
      sha256: "4297de2cfee2dd8b072bd60d5ed29031a9d9d319d9ff14b40dc8aa13de2cad73"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7739534
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 534783
      sha256: "d1fe8ef5fcbd31c598cf40ecbb7c3d46afecd11d8ae2a8b27c7f8c7e276f09d8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.5382, -16.420677, -67.226737, -15.098696]
---

# Amenaza de inundación en la Cuenca Coroico

El mapa muestra la amenaza de inundación en la Cuenca Coroico. El mapa de inundación identifica las siguientes comunidades o poblaciones como posibles áreas afectados por inundaciones: Tomachi, Uyapi, San Juanito, Challanta Pampa, San José de Pelera, Candelaria y Carura. Todas estas localidades están próximas a la cuenca Coroico. Estas áreas están ubicadas cerca de ríos que, durante la temporada de lluvias, podrían experimentar un aumento significativo en el caudal. Sin embargo, debido a que estas zonas se encuentran en áreas de baja elevación, el desbordamiento de los ríos no generaría mayor preocupación. Como se observa al norte de la cuenca, los ríos presentan un mayor flujo de afluentes, lo que incrementa la probabilidad de inundaciones en esta región.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1680
- **Extensión WGS84:** `[-68.5382, -16.420677, -67.226737, -15.098696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_inundacion_en_la_cuenca_coroico_012s5/datapackage.json`).
